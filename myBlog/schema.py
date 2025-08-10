from .models import Post
import graphene
from graphene_django import DjangoObjectType

class PostType(DjangoObjectType):
    class Meta:
        model = Post
        fields = "__all__"

class Query(graphene.ObjectType):
    all_post = graphene.List(PostType)
    post_by_id = graphene.Field(PostType, id=graphene.Int())

    def resolve_all_post(root, info):
        return Post.objects.all()
    
    def resolve_post_by__id(root, info, id):
        return Post.objects.get(id=id)

class CreatePost(graphene.Mutation):
    class Arguments:
        title= graphene.String()
        description=graphene.String()
    post=graphene.Field(PostType)

    def mutate(root, info, title, description):
        post=Post(title=title, description=description)
        post.save()
        return CreatePost(post=post)

class DeletePost(graphene.Mutation):
    class Arguments:
        id=graphene.Int(required=True)

    success = graphene.Boolean()
    def mutate(root,info, id):
        Post.objects.get(id=id).delete()
        return DeletePost(success=True)
class Mutation(graphene.ObjectType):
    create_post = CreatePost.Field()
    delete_post= DeletePost.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)